from flask import Blueprint, jsonify, request
from db import db, Company, JobPosting

api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/companies')
def get_companies():
    companies = db.session.scalars(db.select(Company)).all()
    return jsonify([company.to_dict() for company in companies])


@api_bp.route('/companies/<int:company_id>')
def get_company(company_id):
    company = db.get_or_404(Company, company_id)
    return jsonify(company.to_dict())


@api_bp.route('/jobs')
def get_jobs():
    query = db.select(JobPosting)

    work_model = request.args.get('work_model')
    if work_model:
        query = query.where(JobPosting.work_model == work_model)
            
    location = request.args.get('location')
    if location:
        query = query.join(Company).where(Company.location == location)

    jobs = db.session.scalars(query).all()
    return jsonify([job.to_dict() for job in jobs])


@api_bp.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Nicht gefunden'}), 404