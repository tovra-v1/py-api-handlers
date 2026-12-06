from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01083', methods=['GET'])
	def Handler01083_get():
		return Handler01083_post()

	@app.route('/api/xss-00/Handler01083', methods=['POST'])
	def Handler01083_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler01083': bar}))
		

		return RESPONSE

