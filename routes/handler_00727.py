from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00727', methods=['GET'])
	def Handler00727_get():
		return Handler00727_post()

	@app.route('/api/trustbound-00/Handler00727', methods=['POST'])
	def Handler00727_post():
		RESPONSE = ""

		param = request.args.get("Handler00727")
		if not param:
			param = ""

		TestParam = "This should never happen"
		if 'should' not in TestParam:
			bar = "Ifnot case passed"
		else:
			bar = param

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

