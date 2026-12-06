from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00149', methods=['GET'])
	def Handler00149_get():
		return Handler00149_post()

	@app.route('/api/xss-00/Handler00149', methods=['POST'])
	def Handler00149_post():
		RESPONSE = ""

		param = request.form.get("Handler00149")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00149': bar}))
		

		return RESPONSE

