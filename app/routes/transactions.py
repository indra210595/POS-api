from flask import Blueprint, request, jsonify
from app.models import MemberModel, TransactionModel
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

transaction_bp = Blueprint('transaction', __name__)

# bayar
@transaction_bp.route('/bayar', methods=['POST'])
@jwt_required()
def create_transaction():
    data = request.get_json()
    m_id = data.get('member_id')
    total_belanja = data.get('total_belanja')

    member = MemberModel.query.filter_by(id=m_id).first()
    if not member:
        return jsonify({'message': 'Member not found'}), 404
    
    new_transaction = TransactionModel(total_belanja=total_belanja, member_id=member.id)
    db.session.add(new_transaction)
    db.session.commit()

    return jsonify({
        'status': 'success',
        'message': f'Transaction for member {member.nama} with ID {member.member_id} has been created successfully',
        'total_belanja': total_belanja,
        'poin_earned': int(total_belanja // 10000),
        'poin_total': member.poin + int(total_belanja // 10000)
    }), 201