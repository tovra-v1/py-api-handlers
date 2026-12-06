from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00426', methods=['GET'])
	def Handler00426_get():
		return Handler00426_post()

	@app.route('/api/codeinj-00/Handler00426', methods=['POST'])
	def Handler00426_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00426" in request.form.getlist(name):
				param = name
				break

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

		if not bar.startswith('\'') or not bar.endswith('\'') or '\'' in bar[1:-1]:
			RESPONSE += (
				"Exec argument must be a plain string literal."
			)
			return RESPONSE

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

