from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00436', methods=['GET'])
	def Handler00436_get():
		return Handler00436_post()

	@app.route('/api/xss-00/Handler00436', methods=['POST'])
	def Handler00436_post():
		RESPONSE = ""

		param = request.headers.get("Referer")
		if not param:
		    param = ""

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

