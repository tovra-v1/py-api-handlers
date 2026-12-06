from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01002', methods=['GET'])
	def Handler01002_get():
		return Handler01002_post()

	@app.route('/api/xss-00/Handler01002', methods=['POST'])
	def Handler01002_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

