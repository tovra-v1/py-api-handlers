from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00341', methods=['GET'])
	def Handler00341_get():
		return Handler00341_post()

	@app.route('/api/trustbound-00/Handler00341', methods=['POST'])
	def Handler00341_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00341")
		if not param:
			param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

