from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00845', methods=['GET'])
	def Handler00845_get():
		return Handler00845_post()

	@app.route('/api/xpathi-01/Handler00845', methods=['POST'])
	def Handler00845_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00845")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf99545 = configparser.ConfigParser()
		conf99545.add_section('section99545')
		conf99545.set('section99545', 'keyA-99545', 'a-Value')
		conf99545.set('section99545', 'keyB-99545', param)
		bar = conf99545.get('section99545', 'keyB-99545')

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			nodes = elementpath.select(root, f"/Employees/Employee[@emplid=\'{bar.replace('\'', '&apos;')}\']")
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)


		return RESPONSE

