class Config:
    SECRET_KEY = 'K3y5xFramw0rk'
    DEBUG      = True

class DevelopmentConfig(Config):
    MYSQL_HOST     = 'localhost'
    MYSQL_USER     = 'root'
    MYSQL_PASSWORD = 'mysql'
    MYSQL_DB       = 'partzone'
    MAIL_SERVER    = 'smtp.gmail.com'
    MAIL_PORT      = 587
    MAIL_USE_TLS   = True
    MAIL_DEBUG     = False
    MAIL_USERNAME  = 'yara.martinez3510@alumnos.udg.mx'
    MAIL_PASSWORD  = 'hfkvhooqywrglkar'
    MAIL_DEFAULT_SENDER = ('PartzoneApp', 'yara.martinez3510@alumnos.udg.mx')

config = {
    'development': DevelopmentConfig
}
