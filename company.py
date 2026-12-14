from flask import Blueprint, render_template
from db import db, Company

company_bp = Blueprint('company', __name__)


@company_bp.route('/companies/<int:company_id>')
def company_detail(company_id):
    company = db.get_or_404(Company, company_id)
    return render_template('company_detail.html', company=company)