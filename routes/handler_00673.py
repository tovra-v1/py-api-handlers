from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00673', methods=['GET'])
	def Handler00673_get():
		return Handler00673_post()

	@app.route('/api/xss-00/Handler00673', methods=['POST'])
	def Handler00673_post():
		RESPONSE = ""

		param = request.args.get("Handler00673")
		if not param:
			param = ""

		superstring = f'49441{param}abcd'
		bar = superstring[len('49441'):len(superstring)-5]


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

