from flask import Blueprint, request, jsonify
from app.models import MemberModel
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

member_bp = Blueprint('member', __name__)

# tambah member
@member_bp.route('/', methods=['POST'])
@jwt_required() # cuma admin yang bisa buat member baru, nanti dicek di decorator ini
def create_member():
    current_user_id = get_jwt_identity() # ambil user id dari token

    data = request.get_json()
    nama = data.get('nama')
    member_id = data.get('member_id')

    if MemberModel.query.filter_by(member_id=member_id).first():
        return jsonify({'message': 'Member ID already exists'}), 400
    
    new_member = MemberModel(nama=nama, member_id=member_id)
    db.session.add(new_member)
    db.session.commit()

    return jsonify({
        'status': 'success',
        'message': f'Member {nama} with ID {member_id} has been created successfully'
    }), 201

# list member
@member_bp.route('/', methods=['GET'])
@jwt_required()
def get_members():
    members = MemberModel.query.all()
    member_list = []

    for member in members:
        member_data = {
            'id': member.id,
            'nama': member.nama,
            'member_id': member.member_id,
            'poin': member.poin
        }
        member_list.append(member_data)
    
    return jsonify(member_list), 200

# history transaksi member
@member_bp.route('/<member_id>/history', methods=['GET'])
@jwt_required()
def get_member_history(member_id):
    # cari member berdasarkan "POS_001"
    member = MemberModel.query.filter_by(member_id=member_id).first()
    if not member:
        return jsonify({'message': 'Member not found'}), 404
    
    history = []
    for transaksi in member.transactions:
        history.append({
            'id': transaksi.id,
            'total_belanja': transaksi.total_belanja,
            'tanggal': transaksi.tanggal.strftime('%d-%m-%Y %H:%M:%S')
        })
    
    return jsonify({
        "member_info": {
            "nama": member.nama,
            "member_id": member.member_id,
            "poin": member.poin
        },
        "transaction_history": history
    }), 200


