from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00368', methods=['GET'])
	def Handler00368_get():
		return Handler00368_post()

	@app.route('/api/xpathi-00/Handler00368', methods=['POST'])
	def Handler00368_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00368" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf66599 = configparser.ConfigParser()
		conf66599.add_section('section66599')
		conf66599.set('section66599', 'keyA-66599', 'a-Value')
		conf66599.set('section66599', 'keyB-66599', param)
		bar = conf66599.get('section66599', 'keyB-66599')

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

