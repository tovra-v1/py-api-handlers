from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01084', methods=['GET'])
	def Handler01084_get():
		return Handler01084_post()

	@app.route('/api/xss-01/Handler01084', methods=['POST'])
	def Handler01084_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		superstring = f'58606{param}abcd'
		bar = superstring[len('58606'):len(superstring)-5]


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler01084': bar}))
		

		return RESPONSE

