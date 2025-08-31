from flask import Flask, session, g
import config
from exts import db
from blueprints.user import bp as user_bp
from blueprints.main import bp as main_bp
from blueprints.order import bp as order_bp
from blueprints.goods import bp as good_bp
from flask_migrate import Migrate
from models import UserModel, OrderModel

app = Flask(__name__)
# 绑定配置文件
app.config.from_object(config)

db.init_app(app)

migrate = Migrate(app, db)

app.register_blueprint(user_bp)
app.register_blueprint(main_bp)
app.register_blueprint(order_bp)
app.register_blueprint(good_bp)


# before_request/ before_first_request/ after_request hook
# g = global 全局变量
@app.before_request
def my_before_request():
    user_id = session.get("user_id")
    if user_id:
        user = UserModel.query.get(user_id)
        setattr(g, "user", user)
    else:
        setattr(g, "user", None)


@app.context_processor
def my_context_processor():
    return {"user": g.user}


if __name__ == '__main__':
    app.run()
