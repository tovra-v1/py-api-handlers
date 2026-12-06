from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00169', methods=['GET'])
	def Handler00169_get():
		return Handler00169_post()

	@app.route('/api/xss-00/Handler00169', methods=['POST'])
	def Handler00169_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00169")
		param = ""
		if values:
			param = values[0]

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

