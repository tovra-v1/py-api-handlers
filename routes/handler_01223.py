from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01223', methods=['GET'])
	def Handler01223_get():
		return Handler01223_post()

	@app.route('/api/xss-01/Handler01223', methods=['POST'])
	def Handler01223_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""



		otherarg = "static text"
		RESPONSE += (
			f'param is \'{param}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE


