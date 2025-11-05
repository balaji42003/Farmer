#!/usr/bin/env python
"""
FarmerHub - Direct Market Access for Farmers
Main application entry point
"""

import os
from app import create_app, db
from app.models import User, Product, PriceUpdate, Order, WeatherData, CropInsight

# Create Flask app instance
app = create_app(os.environ.get('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Create shell context for Flask CLI"""
    return {
        'db': db,
        'User': User,
        'Product': Product,
        'PriceUpdate': PriceUpdate,
        'Order': Order,
        'WeatherData': WeatherData,
        'CropInsight': CropInsight
    }

@app.cli.command()
def init_db():
    """Initialize database with demo data"""
    db.create_all()
    print('Database initialized!')

@app.cli.command()
def seed_db():
    """Seed database with demo data"""
    # Check if data already exists
    if User.query.first():
        print('Database already seeded!')
        return
    
    # Create demo farmer user
    farmer = User(
        username='farmer1',
        email='farmer@example.com',
        full_name='Ram Kumar (Farmer)',
        user_type='farmer',
        phone='+91-9876543210',
        location='Punjab'
    )
    farmer.set_password('password123')
    
    # Create demo buyer user
    buyer = User(
        username='buyer1',
        email='buyer@example.com',
        full_name='Priya Singh (Buyer)',
        user_type='buyer',
        phone='+91-9123456789',
        location='Delhi'
    )
    buyer.set_password('password123')
    
    db.session.add(farmer)
    db.session.add(buyer)
    db.session.commit()
    
    # Create demo products
    products = [
        Product(
            name='Organic Tomatoes',
            description='Fresh, organic tomatoes grown without pesticides. Perfect for salads and cooking.',
            category='vegetables',
            crop_type='Tomato',
            base_price=40.0,
            current_price=40.0,
            quantity=500,
            unit='kg',
            quality_grade='premium',
            seller_id=farmer.id,
            is_available=True
        ),
        Product(
            name='Basmati Rice',
            description='Premium long-grain basmati rice. Pure and aromatic.',
            category='grains',
            crop_type='Rice',
            base_price=80.0,
            current_price=80.0,
            quantity=1000,
            unit='kg',
            quality_grade='premium',
            seller_id=farmer.id,
            is_available=True
        ),
        Product(
            name='Fresh Mango (Alphonso)',
            description='Sweet and juicy Alphonso mangoes. Direct from farm.',
            category='fruits',
            crop_type='Mango',
            base_price=150.0,
            current_price=150.0,
            quantity=200,
            unit='kg',
            quality_grade='premium',
            seller_id=farmer.id,
            is_available=True
        ),
        Product(
            name='Onions',
            description='Golden onions, great for cooking. Long shelf life.',
            category='vegetables',
            crop_type='Onion',
            base_price=25.0,
            current_price=25.0,
            quantity=800,
            unit='kg',
            quality_grade='standard',
            seller_id=farmer.id,
            is_available=True
        ),
        Product(
            name='Wheat Grain',
            description='High-quality wheat grain for flour mills.',
            category='grains',
            crop_type='Wheat',
            base_price=35.0,
            current_price=35.0,
            quantity=2000,
            unit='kg',
            quality_grade='standard',
            seller_id=farmer.id,
            is_available=True
        ),
    ]
    
    for product in products:
        db.session.add(product)
    
    db.session.commit()
    print('Database seeded with demo data!')
    print('Demo Credentials:')
    print('  Farmer - Username: farmer1, Password: password123')
    print('  Buyer - Username: buyer1, Password: password123')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
