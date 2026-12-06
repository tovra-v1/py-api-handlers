from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01210', methods=['GET'])
	def Handler01210_get():
		return Handler01210_post()

	@app.route('/api/xss-01/Handler01210', methods=['POST'])
	def Handler01210_post():
		RESPONSE = ""

		values = request.args.getlist("Handler01210")
		param = ""
		if values:
			param = values[0]



		otherarg = "static text"
		RESPONSE += (
			f'param is \'{param}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE


