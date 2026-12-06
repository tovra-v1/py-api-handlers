from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00422', methods=['GET'])
	def Handler00422_get():
		return Handler00422_post()

	@app.route('/api/codeinj-00/Handler00422', methods=['POST'])
	def Handler00422_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00422" in request.form.getlist(name):
				param = name
				break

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

