from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00500', methods=['GET'])
	def Handler00500_get():
		return Handler00500_post()

	@app.route('/api/trustbound-00/Handler00500', methods=['POST'])
	def Handler00500_post():
		RESPONSE = ""

		param = request.headers.get("Handler00500")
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

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

