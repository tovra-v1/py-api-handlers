from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00189', methods=['GET'])
	def Handler00189_get():
		return Handler00189_post()

	@app.route('/api/xss-00/Handler00189', methods=['POST'])
	def Handler00189_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00189")
		param = ""
		if values:
			param = values[0]

		map53820 = {}
		map53820['keyA-53820'] = 'a-Value'
		map53820['keyB-53820'] = param
		map53820['keyC'] = 'another-Value'
		bar = map53820['keyB-53820']


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

