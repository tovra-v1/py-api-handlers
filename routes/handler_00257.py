from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00257', methods=['GET'])
	def Handler00257_get():
		return Handler00257_post()

	@app.route('/api/xss-00/Handler00257', methods=['POST'])
	def Handler00257_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00257")
		param = ""
		if values:
			param = values[0]

		superstring = f'92785{param}abcd'
		bar = superstring[len('92785'):len(superstring)-5]


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00257': bar}))
		

		return RESPONSE

