from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00724', methods=['GET'])
	def Handler00724_get():
		return Handler00724_post()

	@app.route('/api/redirect-00/Handler00724', methods=['POST'])
	def Handler00724_post():
		RESPONSE = ""

		param = request.args.get("Handler00724")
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

		return flask.redirect(bar)

		return RESPONSE

