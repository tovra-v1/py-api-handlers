from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01019', methods=['GET'])
	def Handler01019_get():
		return Handler01019_post()

	@app.route('/api/xss-00/Handler01019', methods=['POST'])
	def Handler01019_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

