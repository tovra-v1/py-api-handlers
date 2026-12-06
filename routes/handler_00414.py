from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00414', methods=['GET'])
	def Handler00414_get():
		return Handler00414_post()

	@app.route('/api/xss-00/Handler00414', methods=['POST'])
	def Handler00414_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00414" in request.form.getlist(name):
				param = name
				break

		import html
		
		bar = html.escape(param)


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00414': bar}))
		

		return RESPONSE

