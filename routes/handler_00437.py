from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00437', methods=['GET'])
	def Handler00437_get():
		return Handler00437_post()

	@app.route('/api/xss-00/Handler00437', methods=['POST'])
	def Handler00437_post():
		RESPONSE = ""

		param = request.headers.get("Referer")
		if not param:
		    param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

