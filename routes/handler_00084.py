from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00084', methods=['GET'])
	def Handler00084_get():
		return Handler00084_post()

	@app.route('/api/xss-00/Handler00084', methods=['POST'])
	def Handler00084_post():
		RESPONSE = ""

		param = request.form.get("Handler00084")
		if not param:
			param = ""

		possible = "ABC"
		guess = possible[1]
		
		match guess:
			case 'A':
				bar = param
			case 'B':
				bar = 'bob'
			case 'C' | 'D':
				bar = param
			case _:
				bar = 'bob\'s your uncle'


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

