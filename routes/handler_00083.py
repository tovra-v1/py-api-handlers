from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00083', methods=['GET'])
	def Handler00083_get():
		return Handler00083_post()

	@app.route('/api/xss-00/Handler00083', methods=['POST'])
	def Handler00083_post():
		RESPONSE = ""

		param = request.form.get("Handler00083")
		if not param:
			param = ""

		num = 86
		
		if 7 * 42 - num > 200:
			bar = 'This_should_always_happen'
		else:
			bar = param


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

