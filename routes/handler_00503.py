from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00503', methods=['GET'])
	def Handler00503_get():
		return Handler00503_post()

	@app.route('/api/codeinj-00/Handler00503', methods=['POST'])
	def Handler00503_post():
		RESPONSE = ""

		param = request.headers.get("Handler00503")
		if not param:
		    param = ""

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

