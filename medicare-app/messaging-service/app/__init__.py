"""
MediCare+ Messaging Service
Standalone microservice for patient messaging
"""

from flask import Flask
import logging
import os

from prometheus_flask_exporter import PrometheusMetrics

from app.messaging import messaging_bp
from app.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def create_app(config_class=Config):

    app = Flask(__name__)
    app.config.from_object(config_class)

    # Prometheus Monitoring
    metrics = PrometheusMetrics(app)

    # Register blueprint
    app.register_blueprint(messaging_bp)

    @app.route('/health')
    def health():
        return {
            'status': 'healthy',
            'service': 'messaging'
        }

    @app.route('/live')
    def live():
        return {'status': 'alive'}

    @app.route('/ready')
    def ready():
        return {'status': 'ready'}

    return app


if __name__ == '__main__':
    app = create_app()
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)