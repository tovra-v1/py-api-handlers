from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01213', methods=['GET'])
	def Handler01213_get():
		return Handler01213_post()

	@app.route('/api/xss-01/Handler01213', methods=['POST'])
	def Handler01213_post():
		RESPONSE = ""

		values = request.args.getlist("Handler01213")
		param = ""
		if values:
			param = values[0]



		RESPONSE += (
			'The value of the param parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler01213': param}))
		

		return RESPONSE


