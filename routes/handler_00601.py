from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00601', methods=['GET'])
	def Handler00601_get():
		return Handler00601_post()

	@app.route('/api/codeinj-00/Handler00601', methods=['POST'])
	def Handler00601_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00601")
		
		if headers:
			param = headers[0]

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

