from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00723', methods=['GET'])
	def Handler00723_get():
		return Handler00723_post()

	@app.route('/api/redirect-00/Handler00723', methods=['POST'])
	def Handler00723_post():
		RESPONSE = ""

		param = request.args.get("Handler00723")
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

		import flask

		return flask.redirect(bar)

		return RESPONSE

