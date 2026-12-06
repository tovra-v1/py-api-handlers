from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00186', methods=['GET'])
	def Handler00186_get():
		return Handler00186_post()

	@app.route('/api/xss-00/Handler00186', methods=['POST'])
	def Handler00186_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00186")
		param = ""
		if values:
			param = values[0]

		import markupsafe
		
		bar = markupsafe.escape(param)


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

