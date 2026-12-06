from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01020', methods=['GET'])
	def Handler01020_get():
		return Handler01020_post()

	@app.route('/api/xss-00/Handler01020', methods=['POST'])
	def Handler01020_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import html
		
		bar = html.escape(param)


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

