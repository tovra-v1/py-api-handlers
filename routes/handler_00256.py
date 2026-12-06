from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00256', methods=['GET'])
	def Handler00256_get():
		return Handler00256_post()

	@app.route('/api/xss-00/Handler00256', methods=['POST'])
	def Handler00256_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00256")
		param = ""
		if values:
			param = values[0]

		num = 86
		
		if 7 * 42 - num > 200:
			bar = 'This_should_always_happen'
		else:
			bar = param


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00256': bar}))
		

		return RESPONSE

