from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00450', methods=['GET'])
	def Handler00450_get():
		return Handler00450_post()

	@app.route('/api/xss-00/Handler00450', methods=['POST'])
	def Handler00450_post():
		RESPONSE = ""

		param = request.headers.get("Referer")
		if not param:
		    param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

