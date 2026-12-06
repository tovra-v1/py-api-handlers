from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01001', methods=['GET'])
	def Handler01001_get():
		return Handler01001_post()

	@app.route('/api/xss-00/Handler01001', methods=['POST'])
	def Handler01001_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		bar = ""
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[0]


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

