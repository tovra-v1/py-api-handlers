from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00597', methods=['GET'])
	def Handler00597_get():
		return Handler00597_post()

	@app.route('/api/redirect-00/Handler00597', methods=['POST'])
	def Handler00597_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00597")
		
		if headers:
			param = headers[0]

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]

		import flask

		return flask.redirect(bar)

		return RESPONSE

