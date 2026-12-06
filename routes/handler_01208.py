from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01208', methods=['GET'])
	def Handler01208_get():
		return Handler01208_post()

	@app.route('/api/redirect-00/Handler01208', methods=['POST'])
	def Handler01208_post():
		RESPONSE = ""

		param = request.args.get("Handler01208")
		if not param:
			param = ""


		import flask

		return flask.redirect(param)

		return RESPONSE


