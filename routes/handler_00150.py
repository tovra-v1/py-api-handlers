from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00150', methods=['GET'])
	def Handler00150_get():
		return Handler00150_post()

	@app.route('/api/xss-00/Handler00150', methods=['POST'])
	def Handler00150_post():
		RESPONSE = ""

		param = request.form.get("Handler00150")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00150': bar}))
		

		return RESPONSE

