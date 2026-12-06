from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00272', methods=['GET'])
	def Handler00272_get():
		return Handler00272_post()

	@app.route('/api/xss-00/Handler00272', methods=['POST'])
	def Handler00272_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00272")
		if not param:
			param = ""

		TestParam = "This should never happen"
		if 'should' not in TestParam:
			bar = "Ifnot case passed"
		else:
			bar = param


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

