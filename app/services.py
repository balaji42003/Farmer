import requests
from flask import current_app
from datetime import datetime

class WeatherService:
    """Service for fetching weather information"""
    
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
    
    @staticmethod
    def get_weather(city):
        """Fetch weather data for a city"""
        try:
            params = {
                'q': city,
                'appid': current_app.config['WEATHER_API_KEY'],
                'units': 'metric'
            }
            response = requests.get(WeatherService.BASE_URL, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'success': True,
                    'temperature': data['main']['temp'],
                    'humidity': data['main']['humidity'],
                    'weather': data['weather'][0]['main'],
                    'description': data['weather'][0]['description'],
                    'wind_speed': data['wind']['speed'],
                    'clouds': data['clouds']['all'],
                    'timestamp': datetime.utcnow()
                }
            else:
                return {
                    'success': False,
                    'error': 'Weather data not found'
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


class CropInsightService:
    """Service for crop insights and recommendations"""
    
    CROP_DATABASE = {
        'wheat': {
            'season': 'Winter',
            'optimal_conditions': 'Cool temperature (15-25°C), moderate rainfall (375-500mm)',
            'expected_yield': '4-5 tons/hectare',
            'market_demand': 'High',
            'typical_price_range': '200-300 per 50kg',
            'growing_tips': 'Plant in November-December. Requires well-drained soil. Ensure proper irrigation during grain formation.'
        },
        'rice': {
            'season': 'Summer',
            'optimal_conditions': 'Warm temperature (20-32°C), high rainfall (1000-1500mm)',
            'expected_yield': '5-7 tons/hectare',
            'market_demand': 'Very High',
            'typical_price_range': '2500-3500 per 50kg',
            'growing_tips': 'Requires flooding. Plant in May-June. Regular weeding essential.'
        },
        'tomato': {
            'season': 'Summer/Winter',
            'optimal_conditions': 'Warm temperature (20-28°C), moderate water',
            'expected_yield': '40-50 tons/hectare',
            'market_demand': 'High',
            'typical_price_range': '1000-2000 per box',
            'growing_tips': 'Support with stakes. Regular pruning. Watch for pests.'
        },
        'potato': {
            'season': 'Winter',
            'optimal_conditions': 'Cool temperature (15-20°C), moderate moisture',
            'expected_yield': '30-40 tons/hectare',
            'market_demand': 'High',
            'typical_price_range': '500-1000 per bag',
            'growing_tips': 'Hill up soil as plants grow. Avoid waterlogging.'
        },
        'onion': {
            'season': 'Winter',
            'optimal_conditions': 'Cool temperature, dry climate during harvest',
            'expected_yield': '25-30 tons/hectare',
            'market_demand': 'High',
            'typical_price_range': '600-1200 per bag',
            'growing_tips': 'Requires good drainage. Day length critical for bulbing.'
        },
        'mango': {
            'season': 'Summer',
            'optimal_conditions': 'Tropical/subtropical, temperature 24-30°C',
            'expected_yield': '10-15 tons/hectare',
            'market_demand': 'Very High',
            'typical_price_range': '3000-6000 per crate',
            'growing_tips': 'Long juvenile period. Requires good sunlight and drainage.'
        }
    }
    
    @staticmethod
    def get_crop_insight(crop_name):
        """Get insights for a specific crop"""
        crop = crop_name.lower().strip()
        if crop in CropInsightService.CROP_DATABASE:
            return {
                'success': True,
                'crop': crop_name,
                'data': CropInsightService.CROP_DATABASE[crop]
            }
        else:
            return {
                'success': False,
                'error': f'Crop insights not available for {crop_name}'
            }
    
    @staticmethod
    def get_all_crops():
        """Get list of all available crops"""
        return list(CropInsightService.CROP_DATABASE.keys())


class PriceService:
    """Service for price tracking and updates"""
    
    @staticmethod
    def calculate_price_change_percentage(old_price, new_price):
        """Calculate percentage change in price"""
        if old_price == 0:
            return 0
        return ((new_price - old_price) / old_price) * 100
    
    @staticmethod
    def validate_price(price):
        """Validate price value"""
        try:
            price_float = float(price)
            if price_float > 0:
                return True, price_float
            else:
                return False, 'Price must be greater than 0'
        except ValueError:
            return False, 'Invalid price format'
