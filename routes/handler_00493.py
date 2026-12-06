from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00493', methods=['GET'])
	def Handler00493_get():
		return Handler00493_post()

	@app.route('/api/xss-00/Handler00493', methods=['POST'])
	def Handler00493_post():
		RESPONSE = ""

		param = request.headers.get("Referer")
		if not param:
		    param = ""

		string80566 = ''
		data12 = ''
		copy = string80566
		string80566 = ''
		string80566 += param
		copy += 'SomeOKString'
		bar = copy


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00493': bar}))
		

		return RESPONSE

