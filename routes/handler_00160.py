from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00160', methods=['GET'])
	def Handler00160_get():
		return Handler00160_post()

	@app.route('/api/codeinj-00/Handler00160', methods=['POST'])
	def Handler00160_post():
		RESPONSE = ""

		param = request.form.get("Handler00160")
		if not param:
			param = ""

		possible = "ABC"
		guess = possible[0]
		
		match guess:
			case 'A':
				bar = param
			case 'B':
				bar = 'bob'
			case 'C' | 'D':
				bar = param
			case _:
				bar = 'bob\'s your uncle'

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

