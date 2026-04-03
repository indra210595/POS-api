from flask import Blueprint, request, jsonify
from app.models import UserModel
from app import db
from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password_hash = data.get('password')

    if UserModel.query.filter_by(username=username).first():
        return jsonify({'message': 'Username already exists'}), 400
    
    new_user = UserModel(username=username)
    new_user.set_password(password_hash)

    db.session.add(new_user)
    db.session.commit()

    return jsonify({'message': 'User registered successfully'}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password_hash = data.get('password')

    user = UserModel.query.filter_by(username=username).first()

    if not user or not user.check_password(password_hash):
        return jsonify({'message': 'Invalid username or password'}), 401
    
    access_token = create_access_token(identity=str(user.id))
    return jsonify({
            'message': 'Login successful',
            'access_token': access_token
        }), 200


# abis buat auth, daftarin ke blueprint di __init__.py