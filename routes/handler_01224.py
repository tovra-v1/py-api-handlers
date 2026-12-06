from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01224', methods=['GET'])
	def Handler01224_get():
		return Handler01224_post()

	@app.route('/api/xss-01/Handler01224', methods=['POST'])
	def Handler01224_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""



		otherarg = "static text"
		RESPONSE += (
			'param is \'%s\' and otherarg is \'%s\'' % (param, otherarg)
		)

		return RESPONSE


