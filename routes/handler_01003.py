from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01003', methods=['GET'])
	def Handler01003_get():
		return Handler01003_post()

	@app.route('/api/xss-00/Handler01003', methods=['POST'])
	def Handler01003_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

