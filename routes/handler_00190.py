from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00190', methods=['GET'])
	def Handler00190_get():
		return Handler00190_post()

	@app.route('/api/xss-00/Handler00190', methods=['POST'])
	def Handler00190_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00190")
		param = ""
		if values:
			param = values[0]

		import html
		
		bar = html.escape(param)


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

