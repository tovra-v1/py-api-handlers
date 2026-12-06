from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01000', methods=['GET'])
	def Handler01000_get():
		return Handler01000_post()

	@app.route('/api/xss-00/Handler01000', methods=['POST'])
	def Handler01000_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

