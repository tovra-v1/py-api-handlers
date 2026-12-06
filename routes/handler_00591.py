from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00591', methods=['GET'])
	def Handler00591_get():
		return Handler00591_post()

	@app.route('/api/xss-00/Handler00591', methods=['POST'])
	def Handler00591_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Referer")
		
		if headers:
			param = headers[0]

		map31207 = {}
		map31207['keyA-31207'] = 'a-Value'
		map31207['keyB-31207'] = param
		map31207['keyC'] = 'another-Value'
		bar = map31207['keyB-31207']


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00591': bar}))
		

		return RESPONSE

