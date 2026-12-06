from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00669', methods=['GET'])
	def Handler00669_get():
		return Handler00669_post()

	@app.route('/api/xss-00/Handler00669', methods=['POST'])
	def Handler00669_post():
		RESPONSE = ""

		param = request.args.get("Handler00669")
		if not param:
			param = ""

		string40799 = 'help'
		string40799 += param
		string40799 += 'snapes on a plane'
		bar = string40799[4:-17]


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

