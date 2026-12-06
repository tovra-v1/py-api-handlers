from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00097', methods=['GET'])
	def Handler00097_get():
		return Handler00097_post()

	@app.route('/api/xss-00/Handler00097', methods=['POST'])
	def Handler00097_post():
		RESPONSE = ""

		param = request.form.get("Handler00097")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

