from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00820', methods=['GET'])
	def Handler00820_get():
		return Handler00820_post()

	@app.route('/api/codeinj-00/Handler00820', methods=['POST'])
	def Handler00820_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00820")
		param = ""
		if values:
			param = values[0]

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

