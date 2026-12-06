from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00366', methods=['GET'])
	def Handler00366_get():
		return Handler00366_post()

	@app.route('/api/xss-00/Handler00366', methods=['POST'])
	def Handler00366_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00366" in request.form.getlist(name):
				param = name
				break

		map99262 = {}
		map99262['keyA-99262'] = 'a-Value'
		map99262['keyB-99262'] = param
		map99262['keyC'] = 'another-Value'
		bar = map99262['keyB-99262']


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

