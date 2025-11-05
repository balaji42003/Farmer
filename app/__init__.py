from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import config
from app.models import db, User, Product, PriceUpdate, Order, WeatherData, CropInsight
from app.forms import RegistrationForm, LoginForm, ProductForm, UpdatePriceForm, OrderForm
from app.services import WeatherService, CropInsightService, PriceService
from datetime import datetime

def create_app(config_name='development'):
    """Application factory function"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints and routes
    register_routes(app)
    
    with app.app_context():
        db.create_all()
    
    return app

def register_routes(app):
    """Register all application routes"""
    
    @app.route('/')
    def index():
        """Home page"""
        products = Product.query.filter_by(is_available=True).limit(8).all()
        return render_template('index.html', products=products)
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """User registration"""
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        form = RegistrationForm()
        if form.validate_on_submit():
            user = User(
                username=form.username.data,
                email=form.email.data,
                full_name=form.full_name.data,
                user_type=form.user_type.data,
                phone=form.phone.data,
                location=form.location.data
            )
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            
            flash(f'Account created successfully! Welcome {form.username.data}', 'success')
            return redirect(url_for('login'))
        
        return render_template('register.html', form=form)
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """User login"""
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            
            if user and user.check_password(form.password.data):
                if not user.is_active:
                    flash('Your account has been deactivated.', 'danger')
                    return redirect(url_for('login'))
                
                login_user(user)
                next_page = request.args.get('next')
                flash(f'Welcome back, {user.username}!', 'success')
                return redirect(next_page) if next_page else redirect(url_for('index'))
            else:
                flash('Invalid username or password.', 'danger')
        
        return render_template('login.html', form=form)
    
    @app.route('/logout')
    @login_required
    def logout():
        """User logout"""
        logout_user()
        flash('You have been logged out.', 'success')
        return redirect(url_for('index'))
    
    # === FARMER ROUTES ===
    
    @app.route('/farmer/dashboard')
    @login_required
    def farmer_dashboard():
        """Farmer dashboard"""
        if current_user.user_type != 'farmer':
            flash('Access denied. This page is for farmers only.', 'danger')
            return redirect(url_for('index'))
        
        products = Product.query.filter_by(seller_id=current_user.id).all()
        total_products = len(products)
        total_orders = Order.query.join(Product).filter(
            Product.seller_id == current_user.id
        ).count()
        
        return render_template('farmer_dashboard.html',
                             products=products,
                             total_products=total_products,
                             total_orders=total_orders)
    
    @app.route('/farmer/add-product', methods=['GET', 'POST'])
    @login_required
    def add_product():
        """Add new product"""
        if current_user.user_type != 'farmer':
            flash('Only farmers can list products.', 'danger')
            return redirect(url_for('index'))
        
        form = ProductForm()
        if form.validate_on_submit():
            try:
                price = float(form.base_price.data)
                quantity = float(form.quantity.data)
                
                product = Product(
                    name=form.name.data,
                    description=form.description.data,
                    category=form.category.data,
                    crop_type=form.crop_type.data,
                    base_price=price,
                    current_price=price,
                    quantity=quantity,
                    unit=form.unit.data,
                    quality_grade=form.quality_grade.data,
                    seller_id=current_user.id,
                    is_available=True
                )
                db.session.add(product)
                db.session.commit()
                flash('Product listed successfully!', 'success')
                return redirect(url_for('farmer_dashboard'))
            except ValueError:
                flash('Invalid price or quantity format.', 'danger')
        
        return render_template('add_product.html', form=form)
    
    @app.route('/farmer/product/<int:product_id>/edit', methods=['GET', 'POST'])
    @login_required
    def edit_product(product_id):
        """Edit product"""
        product = Product.query.get_or_404(product_id)
        
        if product.seller_id != current_user.id:
            flash('You can only edit your own products.', 'danger')
            return redirect(url_for('farmer_dashboard'))
        
        form = ProductForm()
        if form.validate_on_submit():
            try:
                product.name = form.name.data
                product.description = form.description.data
                product.category = form.category.data
                product.crop_type = form.crop_type.data
                product.base_price = float(form.base_price.data)
                product.current_price = float(form.base_price.data)
                product.quantity = float(form.quantity.data)
                product.unit = form.unit.data
                product.quality_grade = form.quality_grade.data
                product.updated_at = datetime.utcnow()
                
                db.session.commit()
                flash('Product updated successfully!', 'success')
                return redirect(url_for('farmer_dashboard'))
            except ValueError:
                flash('Invalid price or quantity format.', 'danger')
        elif request.method == 'GET':
            form.name.data = product.name
            form.description.data = product.description
            form.category.data = product.category
            form.crop_type.data = product.crop_type
            form.base_price.data = str(product.base_price)
            form.quantity.data = str(product.quantity)
            form.unit.data = product.unit
            form.quality_grade.data = product.quality_grade
        
        return render_template('edit_product.html', form=form, product=product)
    
    @app.route('/farmer/product/<int:product_id>/update-price', methods=['GET', 'POST'])
    @login_required
    def update_product_price(product_id):
        """Update product price"""
        product = Product.query.get_or_404(product_id)
        
        if product.seller_id != current_user.id:
            flash('You can only update prices for your own products.', 'danger')
            return redirect(url_for('farmer_dashboard'))
        
        form = UpdatePriceForm()
        if form.validate_on_submit():
            try:
                new_price = float(form.current_price.data)
                if new_price <= 0:
                    flash('Price must be greater than 0.', 'danger')
                else:
                    old_price = product.current_price
                    product.current_price = new_price
                    
                    price_update = PriceUpdate(
                        product_id=product.id,
                        seller_id=current_user.id,
                        old_price=old_price,
                        new_price=new_price,
                        reason=form.reason.data
                    )
                    
                    db.session.add(price_update)
                    product.updated_at = datetime.utcnow()
                    db.session.commit()
                    
                    flash(f'Price updated from {old_price} to {new_price}!', 'success')
                    return redirect(url_for('farmer_dashboard'))
            except ValueError:
                flash('Invalid price format.', 'danger')
        
        return render_template('update_price.html', form=form, product=product)
    
    @app.route('/farmer/product/<int:product_id>/delete', methods=['POST'])
    @login_required
    def delete_product(product_id):
        """Delete product"""
        product = Product.query.get_or_404(product_id)
        
        if product.seller_id != current_user.id:
            flash('You can only delete your own products.', 'danger')
            return redirect(url_for('farmer_dashboard'))
        
        db.session.delete(product)
        db.session.commit()
        flash('Product deleted successfully!', 'success')
        return redirect(url_for('farmer_dashboard'))
    
    @app.route('/farmer/orders')
    @login_required
    def farmer_orders():
        """View orders for farmer's products"""
        if current_user.user_type != 'farmer':
            flash('Access denied.', 'danger')
            return redirect(url_for('index'))
        
        orders = db.session.query(Order).join(Product).filter(
            Product.seller_id == current_user.id
        ).all()
        
        return render_template('farmer_orders.html', orders=orders)
    
    # === BUYER ROUTES ===
    
    @app.route('/products')
    def browse_products():
        """Browse all available products"""
        page = request.args.get('page', 1, type=int)
        category = request.args.get('category', None)
        search = request.args.get('search', None)
        
        query = Product.query.filter_by(is_available=True)
        
        if category:
            query = query.filter_by(category=category)
        
        if search:
            query = query.filter(Product.name.ilike(f'%{search}%'))
        
        products = query.paginate(page=page, per_page=12)
        
        categories = db.session.query(Product.category).filter_by(
            is_available=True
        ).distinct().all()
        categories = [c[0] for c in categories]
        
        return render_template('products.html',
                             products=products,
                             categories=categories,
                             selected_category=category,
                             search=search)
    
    @app.route('/product/<int:product_id>')
    def product_detail(product_id):
        """Product detail page"""
        product = Product.query.get_or_404(product_id)
        
        if not product.is_available:
            flash('This product is not available.', 'warning')
            return redirect(url_for('browse_products'))
        
        price_history = PriceUpdate.query.filter_by(product_id=product_id).order_by(
            PriceUpdate.timestamp.desc()
        ).limit(10).all()
        
        return render_template('product_detail.html',
                             product=product,
                             price_history=price_history)
    
    @app.route('/buyer/checkout/<int:product_id>', methods=['GET', 'POST'])
    @login_required
    def checkout(product_id):
        """Checkout and place order"""
        if current_user.user_type != 'buyer':
            flash('Only buyers can place orders.', 'danger')
            return redirect(url_for('index'))
        
        product = Product.query.get_or_404(product_id)
        
        if not product.is_available:
            flash('This product is not available.', 'danger')
            return redirect(url_for('browse_products'))
        
        form = OrderForm()
        if form.validate_on_submit():
            try:
                quantity = float(form.quantity.data)
                
                if quantity <= 0:
                    flash('Quantity must be greater than 0.', 'danger')
                elif quantity > product.quantity:
                    flash(f'Only {product.quantity} {product.unit} available.', 'danger')
                else:
                    total_price = quantity * product.current_price
                    
                    order = Order(
                        buyer_id=current_user.id,
                        product_id=product.id,
                        quantity=quantity,
                        unit_price=product.current_price,
                        total_price=total_price,
                        delivery_address=form.delivery_address.data,
                        notes=form.notes.data,
                        status='pending'
                    )
                    
                    product.quantity -= quantity
                    if product.quantity == 0:
                        product.is_available = False
                    
                    db.session.add(order)
                    db.session.commit()
                    
                    flash('Order placed successfully!', 'success')
                    return redirect(url_for('buyer_orders'))
            except ValueError:
                flash('Invalid quantity format.', 'danger')
        
        return render_template('checkout.html', form=form, product=product)
    
    @app.route('/buyer/orders')
    @login_required
    def buyer_orders():
        """View buyer's orders"""
        if current_user.user_type != 'buyer':
            flash('Access denied.', 'danger')
            return redirect(url_for('index'))
        
        orders = Order.query.filter_by(buyer_id=current_user.id).order_by(
            Order.created_at.desc()
        ).all()
        
        return render_template('buyer_orders.html', orders=orders)
    
    # === WEATHER & INSIGHTS ===
    
    @app.route('/weather', methods=['GET', 'POST'])
    def weather():
        """Weather information page"""
        weather_data = None
        error = None
        
        if request.method == 'POST':
            city = request.form.get('city')
            if city:
                result = WeatherService.get_weather(city)
                if result['success']:
                    weather_data = result
                else:
                    error = result.get('error')
        
        return render_template('weather.html', weather_data=weather_data, error=error)
    
    @app.route('/crop-insights')
    def crop_insights():
        """Crop insights page"""
        crops = CropInsightService.get_all_crops()
        selected_crop = request.args.get('crop')
        crop_data = None
        
        if selected_crop:
            result = CropInsightService.get_crop_insight(selected_crop)
            if result['success']:
                crop_data = result['data']
        
        return render_template('crop_insights.html', crops=crops, 
                             selected_crop=selected_crop, crop_data=crop_data)
    
    # === PROFILE ===
    
    @app.route('/profile')
    @login_required
    def profile():
        """User profile page"""
        return render_template('profile.html', user=current_user)
    
    # === API ENDPOINTS ===
    
    @app.route('/api/weather/<city>')
    def api_weather(city):
        """API endpoint for weather data"""
        result = WeatherService.get_weather(city)
        return jsonify(result)
    
    @app.route('/api/crop-insight/<crop>')
    def api_crop_insight(crop):
        """API endpoint for crop insights"""
        result = CropInsightService.get_crop_insight(crop)
        return jsonify(result)
    
    # === ERROR HANDLERS ===
    
    @app.errorhandler(404)
    def not_found(error):
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('500.html'), 500


if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5000)
