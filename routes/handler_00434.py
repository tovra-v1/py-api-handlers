from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00434', methods=['GET'])
	def Handler00434_get():
		return Handler00434_post()

	@app.route('/api/deserialization-00/Handler00434', methods=['POST'])
	def Handler00434_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00434" in request.form.getlist(name):
				param = name
				break

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)

		import yaml

		try:
			yobj = yaml.safe_load(bar)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

