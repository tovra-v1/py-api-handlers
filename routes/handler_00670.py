from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00670', methods=['GET'])
	def Handler00670_get():
		return Handler00670_post()

	@app.route('/api/xss-00/Handler00670', methods=['POST'])
	def Handler00670_post():
		RESPONSE = ""

		param = request.args.get("Handler00670")
		if not param:
			param = ""

		string49442 = ''
		data12 = ''
		copy = string49442
		string49442 = ''
		string49442 += param
		copy += 'SomeOKString'
		bar = copy


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

