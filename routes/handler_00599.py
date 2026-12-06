from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00599', methods=['GET'])
	def Handler00599_get():
		return Handler00599_post()

	@app.route('/api/codeinj-00/Handler00599', methods=['POST'])
	def Handler00599_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00599")
		
		if headers:
			param = headers[0]

		bar = ""
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[0]

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

