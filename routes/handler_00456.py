from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00456', methods=['GET'])
	def Handler00456_get():
		return Handler00456_post()

	@app.route('/api/xpathi-00/Handler00456', methods=['POST'])
	def Handler00456_post():
		RESPONSE = ""

		param = request.headers.get("Handler00456")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf10446 = configparser.ConfigParser()
		conf10446.add_section('section10446')
		conf10446.set('section10446', 'keyA-10446', 'a-Value')
		conf10446.set('section10446', 'keyB-10446', param)
		bar = conf10446.get('section10446', 'keyB-10446')

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			query = f"/Employees/Employee[@emplid=\'{bar}\']"
			nodes = elementpath.select(root, query)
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

