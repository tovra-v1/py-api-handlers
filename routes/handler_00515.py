from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00515', methods=['GET'])
	def Handler00515_get():
		return Handler00515_post()

	@app.route('/api/xss-00/Handler00515', methods=['POST'])
	def Handler00515_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Referer")
		
		if headers:
			param = headers[0]

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

