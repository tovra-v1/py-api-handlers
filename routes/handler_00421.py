from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00421', methods=['GET'])
	def Handler00421_get():
		return Handler00421_post()

	@app.route('/api/trustbound-00/Handler00421', methods=['POST'])
	def Handler00421_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00421" in request.form.getlist(name):
				param = name
				break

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

