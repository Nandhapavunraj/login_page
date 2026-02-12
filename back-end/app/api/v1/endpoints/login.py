from flask import Blueprint, request, jsonify
from app.schemas.login import LoginSchema
from app.crud.crud_user import get_user_by_email
from app.core.security import verify_password, create_access_token 
from app.db.session import SessionLocal
from marshmallow import ValidationError

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    
    json_data = request.get_json()
    schema = LoginSchema()
    try:
        data = schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    db = SessionLocal()
    
    
    user = get_user_by_email(db, email=data['email'])
    
    if not user:
        db.close()
        return jsonify({"msg": "Intha email register aagala"}), 404

    
    if not verify_password(data['password'], user.hashed_password):
        db.close()
        return jsonify({"msg": "Password thappu"}), 401

    

    token_data = {"sub": user.email}
    access_token = create_access_token(data=token_data)

    db.close()

    
    return jsonify({
        "msg": "Login Successful!",
        "access_token": access_token,
        "token_type": "bearer"
    }), 200