using System;
using System.Linq;
using MediaBrowser.Common.Plugins;
using MediaBrowser.Common.Configuration;
using MediaBrowser.Model.Serialization;
using MediaBrowser.Controller.Library;
using MediaBrowser.Controller.Entities;
using MediaBrowser.Controller.Entities.Movies;
using MediaBrowser.Controller.Entities.TV;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
namespace Orbit;
public sealed class Plugin : BasePlugin<MediaBrowser.Model.Plugins.BasePluginConfiguration>
{
    public Plugin(IApplicationPaths paths, IXmlSerializer xml) : base(paths,xml) {}
    public override string Name => "Orbit";
    public override Guid Id => new Guid("017af657-15ad-4e53-9b61-6adf0e8954a1");
}
[Authorize]
[ApiController]
[Route("Orbit")]
public class OrbitController(ILibraryManager library) : ControllerBase
{
    [HttpGet("Inventory")]
    public object Inventory()
    {
        var rows = library.GetItemList(new InternalItemsQuery {Recursive=true});
        return new {Marker="Orbit-1", Items=rows.Where(x=>x is Movie || x is Episode).ToDictionary(x=>x.Id.ToString("N"),x=>x.Name)};
    }
}
