from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00668', methods=['GET'])
	def Handler00668_get():
		return Handler00668_post()

	@app.route('/api/xss-00/Handler00668', methods=['POST'])
	def Handler00668_post():
		RESPONSE = ""

		param = request.args.get("Handler00668")
		if not param:
			param = ""

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

