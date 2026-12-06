from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00367', methods=['GET'])
	def Handler00367_get():
		return Handler00367_post()

	@app.route('/api/xss-00/Handler00367', methods=['POST'])
	def Handler00367_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00367" in request.form.getlist(name):
				param = name
				break

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

