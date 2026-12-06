from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00187', methods=['GET'])
	def Handler00187_get():
		return Handler00187_post()

	@app.route('/api/xss-00/Handler00187', methods=['POST'])
	def Handler00187_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00187")
		param = ""
		if values:
			param = values[0]

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

